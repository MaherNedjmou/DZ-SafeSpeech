import React from 'react';
import { AppBar, Toolbar, Typography, Box, useTheme, useMediaQuery } from '@mui/material';
import LanguageToggle from './LanguageToggle';
import { useLanguage } from '../contexts/LanguageContext';

const Header = () => {
  const { t } = useLanguage();
  const theme = useTheme();
  const isMobile = useMediaQuery(theme.breakpoints.down('sm'));
  
  // Custom color palette
  const colors = {
    white: '#FFFFFF',
    black: '#141313',
    darkBlue: '#100C53',
    mediumBlue: '#2F509F',
    lightBlue: '#20E5F6'
  };
  
  return (
    <AppBar 
      position="static" 
      color="transparent" 
      elevation={0}
      sx={{ 
        backdropFilter: 'blur(10px)',
        backgroundColor: `${colors.white}F0`, // More opaque white
        borderBottom: 2,
        borderColor: `${colors.mediumBlue}40`, // Medium blue with transparency
        boxShadow: `0 4px 12px ${colors.darkBlue}15` // Subtle shadow with dark blue
      }}
    >
      <Toolbar>
        <Box 
          display="flex" 
          alignItems="center"
          sx={{ 
            flexGrow: 1 
          }}
        >
          <Box 
            component="div" 
            sx={{ 
              width: 32, 
              height: 32, 
              borderRadius: '50%', 
              background: `linear-gradient(135deg, ${colors.mediumBlue}, ${colors.lightBlue})`,
              mr: 1.5,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              boxShadow: `0 2px 6px ${colors.darkBlue}30`
            }}
          >
            <Typography 
              variant="caption" 
              sx={{ 
                color: colors.white, 
                fontWeight: 'bold',
                fontSize: '1rem'
              }}
            >
              DZ
            </Typography>
          </Box>
          <Typography 
            variant={isMobile ? "subtitle1" : "h6"} 
            component="div" 
            sx={{ 
              fontWeight: 'bold',
              color: colors.darkBlue,
              letterSpacing: '0.5px',
              '& span': {
                color: colors.mediumBlue
              }
            }}
          >
            DZ-<span>SafeText</span>
          </Typography>
        </Box>
        
          <LanguageToggle />
      </Toolbar>
    </AppBar>
  );
};

export default Header;