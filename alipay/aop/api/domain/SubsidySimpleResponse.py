#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ActivitySubsidyModel import ActivitySubsidyModel
from alipay.aop.api.domain.InstallmentIntDiscountModel import InstallmentIntDiscountModel
from alipay.aop.api.domain.ResultMessage import ResultMessage
from alipay.aop.api.domain.VoucherSubsidyModel import VoucherSubsidyModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubsidySimpleResponse(AlipayModel):
    activity_subsidy_list: Optional[List[ActivitySubsidyModel]] = None
    good_item_id: Optional[str] = None
    installment_biz_info: Optional[str] = None
    installment_int_discount_info: Optional[List[InstallmentIntDiscountModel]] = None
    out_order_no: Optional[str] = None
    result_message: Optional[ResultMessage] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
    voucher_subsidy_list: Optional[List[VoucherSubsidyModel]] = None
