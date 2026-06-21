#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundBatchDetailQueryModel(AlipayModel):
    batch_no: Optional[str] = None
    biz_code: Optional[str] = None
    biz_scene: Optional[str] = None
    business_params: Optional[str] = None
    detail_no: Optional[str] = None
    detail_status: Optional[str] = None
    out_batch_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    payee_account: Optional[str] = None
    product_code: Optional[str] = None
    sign_principal: Optional[str] = None
