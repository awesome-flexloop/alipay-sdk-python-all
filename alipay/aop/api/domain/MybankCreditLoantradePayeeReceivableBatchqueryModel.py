#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreditPayUserVO import CreditPayUserVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradePayeeReceivableBatchqueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    order_list: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    platform_order_list: Optional[str] = None
    status_list: Optional[str] = None
    sub_biz_scene: Optional[str] = None
    user_info: Optional[CreditPayUserVO] = None
