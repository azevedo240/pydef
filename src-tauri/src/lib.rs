mod engine;
mod files;

use tauri::{Manager, RunEvent};

#[cfg_attr(mobile, tauri::mobile_entry_point)]
pub fn run() {
    tauri::Builder::default()
        .plugin(tauri_plugin_dialog::init())
        .manage(engine::EngineState::default())
        .setup(|app| {
            if cfg!(debug_assertions) {
                app.handle().plugin(
                    tauri_plugin_log::Builder::default()
                        .level(log::LevelFilter::Info)
                        .build(),
                )?;
            }
            Ok(())
        })
        .invoke_handler(tauri::generate_handler![
            engine::engine_info,
            engine::restart_engine,
            files::read_pdf,
            files::write_pdf,
            files::initial_file,
        ])
        .build(tauri::generate_context!())
        .expect("erro ao construir a aplicação Tauri")
        .run(|app, event| {
            if let RunEvent::Exit = event {
                engine::stop(&app.state::<engine::EngineState>());
            }
        });
}
