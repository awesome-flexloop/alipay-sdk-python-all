#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RoboAirConditionerInfo import RoboAirConditionerInfo
from alipay.aop.api.domain.RoboCarWindowInfo import RoboCarWindowInfo
from alipay.aop.api.domain.RoboFrontLightInfo import RoboFrontLightInfo
from alipay.aop.api.domain.RoboSeatHeatingInfo import RoboSeatHeatingInfo
from alipay.aop.api.domain.RoboWelcomeLightInfo import RoboWelcomeLightInfo
from alipay.aop.api.domain.RoboWhistleInfo import RoboWhistleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RoboCarControlInfo(AlipayModel):
    air_conditioner: Optional[RoboAirConditionerInfo] = None
    car_window: Optional[RoboCarWindowInfo] = None
    front_light: Optional[RoboFrontLightInfo] = None
    seat_heating: Optional[RoboSeatHeatingInfo] = None
    welcome_light: Optional[RoboWelcomeLightInfo] = None
    whistle: Optional[RoboWhistleInfo] = None
