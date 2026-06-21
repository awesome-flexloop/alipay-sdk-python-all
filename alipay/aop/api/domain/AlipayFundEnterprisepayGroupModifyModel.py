#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FundExtInfo import FundExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundEnterprisepayGroupModifyModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    biz_scene: Optional[str] = None
    fund_ext_info: Optional[FundExtInfo] = None
    name: Optional[str] = None
    operation_type_list: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
