#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentBuyoutInfoDTO import RentBuyoutInfoDTO
from alipay.aop.api.domain.RentGoodsDetailInfoDTO import RentGoodsDetailInfoDTO
from alipay.aop.api.domain.RentOfflineShoppingDTO import RentOfflineShoppingDTO
from alipay.aop.api.domain.RentOrderDeliveryInfoDTO import RentOrderDeliveryInfoDTO
from alipay.aop.api.domain.RentOrderPriceInfoDTO import RentOrderPriceInfoDTO
from alipay.aop.api.domain.RentOrderReceiverAddressInfoDTO import RentOrderReceiverAddressInfoDTO
from alipay.aop.api.domain.RentPathInfoDTO import RentPathInfoDTO
from alipay.aop.api.domain.RentPlanInfoDTO import RentPlanInfoDTO
from alipay.aop.api.domain.RentReletInfoDTO import RentReletInfoDTO
from alipay.aop.api.domain.RentSignInfoDTO import RentSignInfoDTO
from alipay.aop.api.domain.RentSubMerchantDTO import RentSubMerchantDTO
from alipay.aop.api.domain.RentSupplementaryInfoDTO import RentSupplementaryInfoDTO
from alipay.aop.api.domain.RentZstInfoDTO import RentZstInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentOrderCreateModel(AlipayModel):
    activity_consult_id: Optional[str] = None
    address_info: Optional[RentOrderReceiverAddressInfoDTO] = None
    biz_identity: Optional[str] = None
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    buyout_info: Optional[RentBuyoutInfoDTO] = None
    buyout_installment_no: Optional[str] = None
    default_receiving_address: Optional[RentOrderReceiverAddressInfoDTO] = None
    delivery_info: Optional[RentOrderDeliveryInfoDTO] = None
    item_infos: Optional[List[RentGoodsDetailInfoDTO]] = None
    memo: Optional[str] = None
    offline_shopping_info: Optional[RentOfflineShoppingDTO] = None
    order_type: Optional[str] = None
    out_order_id: Optional[str] = None
    outer_order_source: Optional[str] = None
    parent_order_id: Optional[str] = None
    path_info: Optional[RentPathInfoDTO] = None
    price_info: Optional[RentOrderPriceInfoDTO] = None
    relet_info: Optional[RentReletInfoDTO] = None
    rent_plan_info: Optional[RentPlanInfoDTO] = None
    rent_sign_info: Optional[RentSignInfoDTO] = None
    service_provider_model: Optional[str] = None
    source_id: Optional[str] = None
    sub_merchant: Optional[RentSubMerchantDTO] = None
    supplementary_info: Optional[RentSupplementaryInfoDTO] = None
    title: Optional[str] = None
    trade_app_id: Optional[str] = None
    zst_info: Optional[RentZstInfoDTO] = None
