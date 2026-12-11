import { createTheme } from '@mui/material/styles';

const theme = createTheme({
  // O MUI calcula variações de cor e não aceita var(); os componentes de
  // tela usam os tokens --mr-* do index.css, que acompanham claro/escuro.
  palette: {
    mode: 'dark',
    primary: { main: '#d9a832', dark: '#9c7716', contrastText: '#1a1405' },
    secondary: { main: '#5fb3e4' },
    warning: { main: '#f2c14e' },
    error: { main: '#f07070' },
    background: { default: '#0f0e0c', paper: '#1a1814' },
    text: { primary: '#f4efe4', secondary: '#b3a993' },
    divider: '#34302a',
  },
  shape: { borderRadius: 0 },
  typography: {
    fontFamily: 'Nunito, "Segoe UI", system-ui, sans-serif',
    button: { fontFamily: '"Pixelify Sans", ui-monospace, monospace', fontWeight: 700, textTransform: 'none' },
    h1: { fontFamily: '"Pixelify Sans", ui-monospace, monospace', fontWeight: 700 },
    h2: { fontFamily: '"Pixelify Sans", ui-monospace, monospace', fontWeight: 700 },
    h3: { fontFamily: '"Pixelify Sans", ui-monospace, monospace', fontWeight: 700 },
  },
  components: {
    MuiCssBaseline: { styleOverrides: { body: { backgroundColor: 'var(--mr-canvas)' } } },
  },
});

export default theme;
