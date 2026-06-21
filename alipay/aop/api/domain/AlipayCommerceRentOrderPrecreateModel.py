#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentBuyerIdentityInfo import RentBuyerIdentityInfo
from alipay.aop.api.domain.RentGoodsDetailInfoDTO import RentGoodsDetailInfoDTO
from alipay.aop.api.domain.RentOrderDeliveryInfoDTO import RentOrderDeliveryInfoDTO
from alipay.aop.api.domain.RentOrderPriceInfoDTO import RentOrderPriceInfoDTO
from alipay.aop.api.domain.RentOrderReceiverAddressInfoDTO import RentOrderReceiverAddressInfoDTO
from alipay.aop.api.domain.RentPlanInfoDTO import RentPlanInfoDTO
from alipay.aop.api.domain.RentSignInfoDTO import RentSignInfoDTO
from alipay.aop.api.domain.RentSubMerchantDTO import RentSubMerchantDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentOrderPrecreateModel(AlipayModel):
    activity_consult_id: Optional[str] = None
    address_info: Optional[RentOrderReceiverAddressInfoDTO] = None
    buyer_identity_info: Optional[RentBuyerIdentityInfo] = None
    cancel_back_link: Optional[str] = None
    default_receiving_address: Optional[RentOrderReceiverAddressInfoDTO] = None
    delivery_info: Optional[RentOrderDeliveryInfoDTO] = None
    extend_params: Optional[str] = None
    item_infos: Optional[List[RentGoodsDetailInfoDTO]] = None
    memo: Optional[str] = None
    out_order_id: Optional[str] = None
    out_order_source: Optional[str] = None
    price_info: Optional[RentOrderPriceInfoDTO] = None
    rent_plan_info: Optional[RentPlanInfoDTO] = None
    rent_sign_info: Optional[RentSignInfoDTO] = None
    return_back_link: Optional[str] = None
    sub_merchant: Optional[RentSubMerchantDTO] = None
    title: Optional[str] = None
    trade_app_id: Optional[str] = None
