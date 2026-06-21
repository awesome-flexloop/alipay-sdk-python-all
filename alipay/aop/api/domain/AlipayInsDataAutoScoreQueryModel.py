#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsDataAutoScoreQueryModel(AlipayModel):
    area_id: Optional[str] = None
    biz_no: Optional[str] = None
    biz_type: Optional[str] = None
    car_frame_no: Optional[str] = None
    car_no: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    ext_info: Optional[str] = None
    role_type: Optional[str] = None
    score_type: Optional[str] = None
    uuid: Optional[str] = None
