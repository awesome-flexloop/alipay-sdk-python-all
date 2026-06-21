#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AllocSignBizParam import AllocSignBizParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundAllocSignAddModel(AlipayModel):
    alloc_sign_biz_param: Optional[AllocSignBizParam] = None
    biz_scene: Optional[str] = None
    channel: Optional[str] = None
    identity: Optional[str] = None
    identity_name: Optional[str] = None
    identity_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
