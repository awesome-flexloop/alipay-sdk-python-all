#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AllocAmountInfoDTO import AllocAmountInfoDTO
from alipay.aop.api.domain.GoodsInfoModifyDTO import GoodsInfoModifyDTO
from alipay.aop.api.domain.MiniDeliveryInfoUpdateDTO import MiniDeliveryInfoUpdateDTO
from alipay.aop.api.domain.MiniOrderAddressInfoDTO import MiniOrderAddressInfoDTO
from alipay.aop.api.domain.MiniReceiverAddressInfoDTO import MiniReceiverAddressInfoDTO
from alipay.aop.api.domain.PriceInfoModifyDTO import PriceInfoModifyDTO
from alipay.aop.api.domain.StagePayPlanDTO import StagePayPlanDTO
from alipay.aop.api.domain.SubMerchantModifyDTO import SubMerchantModifyDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniOrderModifyModel(AlipayModel):
    address_info: Optional[MiniReceiverAddressInfoDTO] = None
    alloc_amount_info: Optional[AllocAmountInfoDTO] = None
    delivery_detail: Optional[MiniDeliveryInfoUpdateDTO] = None
    item_infos: Optional[List[GoodsInfoModifyDTO]] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    price_info: Optional[PriceInfoModifyDTO] = None
    send_address_info: Optional[MiniOrderAddressInfoDTO] = None
    stage_pay_plans: Optional[List[StagePayPlanDTO]] = None
    sub_merchant: Optional[SubMerchantModifyDTO] = None
    user_id: Optional[str] = None
