#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasInsuranceriskGetModel(AlipayModel):
    cert_no_code: Optional[str] = None
    data_type: Optional[str] = None
    request_id: Optional[str] = None
    scene_code: Optional[str] = None
    telephone_num: Optional[str] = None
