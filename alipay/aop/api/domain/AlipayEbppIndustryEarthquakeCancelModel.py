#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MQTTHeaderParam import MQTTHeaderParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryEarthquakeCancelModel(AlipayModel):
    mqtt_header: Optional[List[MQTTHeaderParam]] = None
    source: Optional[str] = None
    source_id: Optional[str] = None
