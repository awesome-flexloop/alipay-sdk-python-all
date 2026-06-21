#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsCertificateApiDTO(AlipayModel):
    biz_data: Optional[str] = None
    certificate_no: Optional[str] = None
    certificate_type: Optional[str] = None
    effect_time: Optional[str] = None
    expire_time: Optional[str] = None
    face_value: Optional[str] = None
    ins_policy_no: Optional[str] = None
    inst_id: Optional[str] = None
    order_id: Optional[str] = None
    order_source: Optional[str] = None
    out_biz_no: Optional[str] = None
    owner_uid: Optional[str] = None
    status: Optional[str] = None
    use_time: Optional[str] = None
    user_uid: Optional[str] = None
