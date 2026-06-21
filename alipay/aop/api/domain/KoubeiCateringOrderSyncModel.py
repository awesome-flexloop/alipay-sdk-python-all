#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DiscountInfos import DiscountInfos
from alipay.aop.api.domain.DishList import DishList
from alipay.aop.api.domain.OtherAmountInfos import OtherAmountInfos
from alipay.aop.api.domain.PaymentList import PaymentList
from alipay.aop.api.domain.RefundList import RefundList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringOrderSyncModel(AlipayModel):
    adjust_amount: Optional[str] = None
    amount: Optional[str] = None
    biz_product: Optional[str] = None
    business_type: Optional[str] = None
    dinner_type: Optional[str] = None
    discount_amount: Optional[str] = None
    discount_infos: Optional[List[DiscountInfos]] = None
    dish_amount: Optional[str] = None
    dish_list: Optional[List[DishList]] = None
    ext_infos: Optional[str] = None
    koubei_payment_amount: Optional[str] = None
    offline_payment_amount: Optional[str] = None
    order_id: Optional[str] = None
    order_style: Optional[str] = None
    order_time: Optional[str] = None
    other_amount_discountable: Optional[str] = None
    other_amount_infos: Optional[List[OtherAmountInfos]] = None
    other_amount_undiscountable: Optional[str] = None
    out_biz_no: Optional[str] = None
    partner_id: Optional[str] = None
    pay_style: Optional[str] = None
    payment_list: Optional[List[PaymentList]] = None
    people_num: Optional[str] = None
    pos_version: Optional[str] = None
    receivable_amount: Optional[str] = None
    refund_list: Optional[List[RefundList]] = None
    shop_id: Optional[str] = None
    status: Optional[str] = None
    table_no: Optional[str] = None
    total_paymented_amount: Optional[str] = None
    use_online_promotion_flag: Optional[str] = None
