#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MarketTargetConfigurationActionProperty import MarketTargetConfigurationActionProperty
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MarketTargetConfiguration(AlipayModel):
    action_property_list: Optional[List[MarketTargetConfigurationActionProperty]] = None
