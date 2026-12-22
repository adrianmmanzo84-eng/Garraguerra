// Anuncios con recompensa (AdMob) para la app de Android/iOS. En el navegador no hace nada:
// el juego usa la simulación. El flujo Release cambia test a false solo en el archivo para Play; no cambiarlo acá.
(function(){
  var CFG={
    test:true,                                           // true = anuncios de prueba de Google
    rewardedId:'ca-app-pub-1091044770003687/6882893415', // ID real de la unidad «Con recompensa»
    testRewardedId:'ca-app-pub-3940256099942544/5224354917'
  };
  var C=window.Capacitor;
  if(!C||!C.isNativePlatform||!C.isNativePlatform())return;
  var A=C.Plugins&&C.Plugins.AdMob;if(!A)return;
  var ready=false,loading=false,canAsk=false,busy=false,cb=null;
  var id=function(){return CFG.test?CFG.testRewardedId:CFG.rewardedId};
  function load(){
    if(ready||loading||!canAsk)return;loading=true;
    A.prepareRewardVideoAd({adId:id(),isTesting:CFG.test}).then(function(){ready=true;loading=false}).catch(function(){loading=false;setTimeout(load,30000)});
  }
  function finish(ok){var c=cb;cb=null;busy=false;ready=false;if(c){try{ok?c.ok():c.fail()}catch(e){}}load()}
  var got=false;
  A.addListener('onRewardedVideoAdReward',function(){got=true});
  A.addListener('onRewardedVideoAdDismissed',function(){var g=got;got=false;finish(g)});
  A.addListener('onRewardedVideoAdFailedToShow',function(){got=false;finish(false)});
  (async function(){
    try{
      var ci=await A.requestConsentInfo();
      if(ci.status==='REQUIRED'&&ci.isConsentFormAvailable)ci=await A.showConsentForm();
      canAsk=ci.canRequestAds!==false;
    }catch(e){canAsk=true}
    try{await A.initialize({initializeForTesting:CFG.test})}catch(e){}
    load();
  })();
  window.ClawsAds={
    showRewarded:function(onReward,onFail){
      if(busy)return;
      if(!ready){load();onFail&&onFail();return}
      busy=true;got=false;cb={ok:onReward,fail:onFail||function(){}};
      A.showRewardVideoAd().catch(function(){finish(false)});
    },
    privacy:function(){try{return A.showPrivacyOptionsForm()}catch(e){}}
  };
})();
