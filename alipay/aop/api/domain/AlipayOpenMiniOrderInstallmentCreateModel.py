#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AttrExtInfoDTO import AttrExtInfoDTO
from alipay.aop.api.domain.InstallmentNoInfoDTO import InstallmentNoInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniOrderInstallmentCreateModel(AlipayModel):
    addon_period_num: Optional[str] = None
    attr_ext_info_list: Optional[List[AttrExtInfoDTO]] = None
    installment_no: Optional[str] = None
    installment_no_info_list: Optional[List[InstallmentNoInfoDTO]] = None
    installment_no_type: Optional[str] = None
    installment_price: Optional[str] = None
    is_finish_performance: Optional[str] = None
    is_sync_pay: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_installment_order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    pay_channel: Optional[str] = None
    pay_product_code: Optional[str] = None
    pay_time: Optional[str] = None
    period_num: Optional[str] = None
    stage_no: Optional[str] = None
    trade_no: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
