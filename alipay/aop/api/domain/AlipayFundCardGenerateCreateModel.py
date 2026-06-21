#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FundCardGenerateOrder import FundCardGenerateOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundCardGenerateCreateModel(AlipayModel):
    agreement_no: Optional[str] = None
    biz_scene: Optional[str] = None
    fund_source: Optional[str] = None
    fund_source_cert: Optional[str] = None
    order_list: Optional[List[FundCardGenerateOrder]] = None
    out_request_no: Optional[str] = None
    product_code: Optional[str] = None
