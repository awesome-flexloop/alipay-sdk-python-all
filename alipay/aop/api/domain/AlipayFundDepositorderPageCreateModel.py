#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DepositPayeeInfoDTO import DepositPayeeInfoDTO
from alipay.aop.api.domain.DepositPayerInfoDTO import DepositPayerInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundDepositorderPageCreateModel(AlipayModel):
    amount: Optional[str] = None
    apply_link_type: Optional[str] = None
    back_url: Optional[str] = None
    biz_scene: Optional[str] = None
    channel: Optional[str] = None
    order_title: Optional[str] = None
    out_biz_no: Optional[str] = None
    passback_params: Optional[str] = None
    payee_info: Optional[DepositPayeeInfoDTO] = None
    payer_info: Optional[DepositPayerInfoDTO] = None
    product_code: Optional[str] = None
    remark: Optional[str] = None
