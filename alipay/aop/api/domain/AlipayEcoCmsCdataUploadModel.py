#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCmsCdataUploadModel(AlipayModel):
    attribute: Optional[str] = None
    category: Optional[str] = None
    exp_time: Optional[str] = None
    merch_id: Optional[str] = None
    op_data: Optional[str] = None
    scene_data: Optional[str] = None
    start_time: Optional[str] = None
    syn: Optional[str] = None
    t_v: Optional[str] = None
    tamplate_id: Optional[str] = None
    target_id: Optional[str] = None
