//! Lança o motor Python local e guarda a porta e o token que ele anuncia.
//!
//! Protocolo: o motor escreve uma linha JSON `{"port", "token", "version"}` no stdout e
//! termina sozinho quando o seu stdin fecha. Por isso guardamos o `Child` (com o stdin aberto)
//! enquanto a app vive; ao largá-lo, o stdin fecha e o motor sai.

use std::io::{BufRead, BufReader};
use std::path::PathBuf;
use std::process::{Child, Command, Stdio};
use std::sync::Mutex;
use std::sync::mpsc;
use std::time::Duration;

use serde::{Deserialize, Serialize};
use tauri::{AppHandle, Manager, State};

const HANDSHAKE_TIMEOUT: Duration = Duration::from_secs(10);

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct EngineInfo {
    pub port: u16,
    pub token: String,
    pub version: String,
}

#[derive(Serialize)]
#[serde(rename_all = "camelCase")]
pub struct EngineConnection {
    base_url: String,
    token: String,
    version: String,
}

#[derive(Default)]
pub struct EngineState(Mutex<Option<(Child, EngineInfo)>>);

fn engine_command(app: &AppHandle) -> Result<Command, String> {
    if cfg!(debug_assertions) {
        // Em desenvolvimento usa o ambiente virtual criado por `uv sync` em engine/.
        let engine_dir = PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("..").join("engine");
        let python = engine_dir.join(".venv").join("Scripts").join("python.exe");
        let mut cmd = Command::new(python);
        cmd.args(["-m", "pydef_engine"]).current_dir(engine_dir);
        Ok(cmd)
    } else {
        let exe = app
            .path()
            .resource_dir()
            .map_err(|e| e.to_string())?
            .join("engine")
            .join("pydef_engine.exe");
        Ok(Command::new(exe))
    }
}

fn spawn(app: &AppHandle) -> Result<(Child, EngineInfo), String> {
    let mut cmd = engine_command(app)?;
    cmd.stdin(Stdio::piped()).stdout(Stdio::piped()).stderr(Stdio::inherit());
    #[cfg(windows)]
    {
        use std::os::windows::process::CommandExt;
        const CREATE_NO_WINDOW: u32 = 0x0800_0000;
        cmd.creation_flags(CREATE_NO_WINDOW);
    }

    let mut child = cmd.spawn().map_err(|e| format!("não foi possível lançar o motor: {e}"))?;
    let stdout = child.stdout.take().ok_or("motor sem stdout")?;

    let (tx, rx) = mpsc::channel();
    std::thread::spawn(move || {
        let mut line = String::new();
        let result = BufReader::new(stdout).read_line(&mut line).map(|_| line);
        let _ = tx.send(result);
    });

    let line = match rx.recv_timeout(HANDSHAKE_TIMEOUT) {
        Ok(Ok(line)) if !line.trim().is_empty() => line,
        other => {
            let _ = child.kill();
            return Err(match other {
                Err(_) => "o motor não respondeu a tempo".into(),
                _ => "o motor terminou durante o arranque".into(),
            });
        }
    };
    let info: EngineInfo = serde_json::from_str(line.trim()).map_err(|e| {
        let _ = child.kill();
        format!("resposta inválida do motor: {e}")
    })?;
    Ok((child, info))
}

fn connection(info: &EngineInfo) -> EngineConnection {
    EngineConnection {
        base_url: format!("http://127.0.0.1:{}", info.port),
        token: info.token.clone(),
        version: info.version.clone(),
    }
}

/// Liga o motor se ainda não estiver ligado (ou se tiver morrido) e devolve a ligação.
#[tauri::command]
pub fn engine_info(app: AppHandle, state: State<'_, EngineState>) -> Result<EngineConnection, String> {
    let mut guard = state.0.lock().map_err(|_| "estado do motor corrompido")?;
    if let Some((child, info)) = guard.as_mut() {
        if matches!(child.try_wait(), Ok(None)) {
            return Ok(connection(info));
        }
    }
    let (child, info) = spawn(&app)?;
    let conn = connection(&info);
    *guard = Some((child, info));
    Ok(conn)
}

#[tauri::command]
pub fn restart_engine(app: AppHandle, state: State<'_, EngineState>) -> Result<EngineConnection, String> {
    stop(&state);
    engine_info(app, state)
}

pub fn stop(state: &EngineState) {
    if let Ok(mut guard) = state.0.lock() {
        if let Some((mut child, _)) = guard.take() {
            let _ = child.kill();
            let _ = child.wait();
        }
    }
}
