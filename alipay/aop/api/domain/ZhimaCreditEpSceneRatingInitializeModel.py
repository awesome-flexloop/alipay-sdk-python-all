#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpSceneRatingInitializeModel(AlipayModel):
    apply_amount: Optional[str] = None
    biz_ext_param: Optional[str] = None
    credit_category: Optional[str] = None
    ep_cert_no: Optional[str] = None
    ep_name: Optional[str] = None
    evaluate_type: Optional[str] = None
    m_category: Optional[str] = None
    member_type: Optional[str] = None
    out_order_no: Optional[str] = None
    product_code: Optional[str] = None
    user_id: Optional[str] = None
