//! Leitura e escrita de PDFs no disco.
//!
//! A escrita é atómica: grava num ficheiro temporário ao lado e só depois o renomeia por cima
//! do original, por isso um corte a meio nunca deixa um PDF meio escrito.

use std::fs;
use std::io::Write;
use std::path::{Path, PathBuf};

use percent_encoding::percent_decode_str;
use tauri::ipc::{InvokeBody, Request, Response};

#[tauri::command]
pub fn read_pdf(path: String) -> Result<Response, String> {
    fs::read(&path)
        .map(Response::new)
        .map_err(|e| format!("não foi possível ler {path}: {e}"))
}

/// Corpo do pedido = bytes do PDF; cabeçalho `x-path` = caminho de destino (URL-encoded).
#[tauri::command]
pub fn write_pdf(request: Request<'_>) -> Result<(), String> {
    let InvokeBody::Raw(bytes) = request.body() else {
        return Err("corpo do pedido tem de ser binário".into());
    };
    let encoded = request
        .headers()
        .get("x-path")
        .and_then(|v| v.to_str().ok())
        .ok_or("falta o cabeçalho x-path")?;
    let path = percent_decode_str(encoded)
        .decode_utf8()
        .map_err(|e| format!("caminho inválido: {e}"))?;
    write_atomic(Path::new(path.as_ref()), bytes).map_err(|e| format!("não foi possível guardar: {e}"))
}

fn temp_path(target: &Path) -> PathBuf {
    let mut name = target.file_name().unwrap_or_default().to_os_string();
    name.push(".pydef-tmp");
    target.with_file_name(name)
}

pub fn write_atomic(target: &Path, bytes: &[u8]) -> std::io::Result<()> {
    let tmp = temp_path(target);
    let result = (|| {
        let mut file = fs::File::create(&tmp)?;
        file.write_all(bytes)?;
        file.sync_all()?;
        drop(file);
        // No Windows, std::fs::rename substitui o destino se já existir.
        fs::rename(&tmp, target)
    })();
    if result.is_err() {
        let _ = fs::remove_file(&tmp);
    }
    result
}

/// Ficheiro passado na linha de comandos (abrir um .pdf com duplo clique).
#[tauri::command]
pub fn initial_file() -> Option<String> {
    std::env::args()
        .skip(1)
        .find(|a| a.to_lowercase().ends_with(".pdf") && Path::new(a).is_file())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn atomic_write_replaces_existing_file_and_leaves_no_temp() {
        let dir = std::env::temp_dir().join(format!("pydef-test-{}", std::process::id()));
        fs::create_dir_all(&dir).unwrap();
        let target = dir.join("contrato ação.pdf");
        fs::write(&target, b"antigo").unwrap();

        write_atomic(&target, b"novo").unwrap();

        assert_eq!(fs::read(&target).unwrap(), b"novo");
        assert!(!temp_path(&target).exists());
        fs::remove_dir_all(&dir).unwrap();
    }
}
