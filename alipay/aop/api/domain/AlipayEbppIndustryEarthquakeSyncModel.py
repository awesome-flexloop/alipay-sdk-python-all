#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MQTTHeaderParam import MQTTHeaderParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryEarthquakeSyncModel(AlipayModel):
    ad_code: Optional[str] = None
    epi_depth: Optional[str] = None
    epi_intensity: Optional[str] = None
    epi_lat: Optional[str] = None
    epi_lon: Optional[str] = None
    event_type: Optional[str] = None
    loc_name: Optional[str] = None
    magnitude: Optional[str] = None
    mqtt_header: Optional[List[MQTTHeaderParam]] = None
    msg_type: Optional[str] = None
    ori_time: Optional[str] = None
    source: Optional[str] = None
    source_id: Optional[str] = None
    warning_level: Optional[str] = None
