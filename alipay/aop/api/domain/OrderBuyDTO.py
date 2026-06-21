#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AllocAmountInfoDTO import AllocAmountInfoDTO
from alipay.aop.api.domain.ContactInfoDTO import ContactInfoDTO
from alipay.aop.api.domain.CreditInfoDTO import CreditInfoDTO
from alipay.aop.api.domain.LogisticsInfoDTO import LogisticsInfoDTO
from alipay.aop.api.domain.MiniOrderAddressInfoDTO import MiniOrderAddressInfoDTO
from alipay.aop.api.domain.MiniOrderDetailDTO import MiniOrderDetailDTO
from alipay.aop.api.domain.MiniOrderExtInfoDTO import MiniOrderExtInfoDTO
from alipay.aop.api.domain.MiniReceiverAddressInfoDTO import MiniReceiverAddressInfoDTO
from alipay.aop.api.domain.ShopInfoDTO import ShopInfoDTO
from alipay.aop.api.domain.SubMerchantDTO import SubMerchantDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderBuyDTO(AlipayModel):
    address_info: Optional[MiniReceiverAddressInfoDTO] = None
    alloc_amount_info: Optional[AllocAmountInfoDTO] = None
    confirm_timeout_express: Optional[str] = None
    contact_info: Optional[ContactInfoDTO] = None
    credit_info: Optional[CreditInfoDTO] = None
    default_receiving_address: Optional[MiniReceiverAddressInfoDTO] = None
    delivery_detail: Optional[LogisticsInfoDTO] = None
    ext_info: Optional[MiniOrderExtInfoDTO] = None
    memo: Optional[str] = None
    merchant_biz_type: Optional[str] = None
    order_detail: Optional[MiniOrderDetailDTO] = None
    out_order_id: Optional[str] = None
    path: Optional[str] = None
    seller_id: Optional[str] = None
    send_address_info: Optional[MiniOrderAddressInfoDTO] = None
    service_provider_model: Optional[str] = None
    service_type: Optional[str] = None
    shop_info: Optional[ShopInfoDTO] = None
    sub_merchant: Optional[SubMerchantDTO] = None
    title: Optional[str] = None
    trade_app_id: Optional[str] = None
