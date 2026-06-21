#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InputScheduleLine import InputScheduleLine
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAiserviceCloudbusScheduletaskodAddModel(AlipayModel):
    app_version: Optional[str] = None
    city_code: Optional[str] = None
    config_id: Optional[str] = None
    corp_id: Optional[str] = None
    line_info: Optional[List[InputScheduleLine]] = None
    task_name: Optional[str] = None
