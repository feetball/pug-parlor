// Sophie's Pug Parlor - desktop wrapper (Windows, macOS, Linux). Loads the offline build from ./app.
const { app, BrowserWindow, Menu, shell } = require('electron');
const path = require('path');

function create() {
  const win = new BrowserWindow({
    width: 1280, height: 860, minWidth: 800, minHeight: 560,
    backgroundColor: '#2B1D31', title: "Sophie's Pug Parlor", autoHideMenuBar: true,
    icon: path.join(__dirname, 'app', 'icons', 'icon-512.png'),
    webPreferences: { contextIsolation: true, sandbox: true }
  });
  win.loadFile(path.join(__dirname, 'app', 'index.html'));
  win.webContents.on('before-input-event', (e, input) => {
    if (input.type === 'keyDown' && input.key === 'F11') { win.setFullScreen(!win.isFullScreen()); e.preventDefault(); }
  });
  // links (for example in the credits) open in the user's browser, not inside the game
  win.webContents.setWindowOpenHandler(({ url }) => { if (/^https?:/.test(url)) shell.openExternal(url); return { action: 'deny' }; });
  win.webContents.on('will-navigate', (e, url) => {
    if (!url.startsWith('file:')) { e.preventDefault(); if (/^https?:/.test(url)) shell.openExternal(url); }
  });
}

// macOS expects an app menu (Quit, Hide, full screen); Windows and Linux get no menu bar
Menu.setApplicationMenu(process.platform === 'darwin' ? Menu.buildFromTemplate([
  { role: 'appMenu' },
  { label: 'View', submenu: [{ role: 'togglefullscreen' }] },
  { role: 'windowMenu' }
]) : null);

app.whenReady().then(create);
app.on('window-all-closed', () => app.quit());
