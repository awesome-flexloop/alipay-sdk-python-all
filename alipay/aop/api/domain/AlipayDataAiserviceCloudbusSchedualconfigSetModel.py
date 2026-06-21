#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAiserviceCloudbusSchedualconfigSetModel(AlipayModel):
    app_version: Optional[str] = None
    city_code: Optional[str] = None
    config_name: Optional[str] = None
    corp_id: Optional[str] = None
    date: Optional[str] = None
