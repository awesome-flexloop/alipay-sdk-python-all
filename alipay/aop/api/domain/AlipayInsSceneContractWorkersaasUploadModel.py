#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneContractWorkersaasUploadModel(AlipayModel):
    files: Optional[str] = None
    id_card: Optional[str] = None
    payload: Optional[str] = None
    phone: Optional[str] = None
    real_name: Optional[str] = None
    sign_order_no: Optional[str] = None
    sign_time: Optional[str] = None
