#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAiserviceCloudbusScheduletriptimeGetModel(AlipayModel):
    aggregate_type: Optional[str] = None
    app_version: Optional[str] = None
    city_code: Optional[str] = None
    config_id: Optional[str] = None
    corp_id: Optional[str] = None
    time_span: Optional[str] = None
