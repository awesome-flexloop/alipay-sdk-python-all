#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataIotdataBaiCargocountQueryModel(AlipayModel):
    camera_id: Optional[str] = None
    counting_params: Optional[str] = None
    counting_time: Optional[str] = None
    input_frame: Optional[str] = None
    input_template: Optional[str] = None
