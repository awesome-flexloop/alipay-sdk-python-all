#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BelongMerchantInfoDTO import BelongMerchantInfoDTO
from alipay.aop.api.domain.DiscountInfoDataDTO import DiscountInfoDataDTO
from alipay.aop.api.domain.EnviromentalInfoDTO import EnviromentalInfoDTO
from alipay.aop.api.domain.GoodExpirationListDTO import GoodExpirationListDTO
from alipay.aop.api.domain.GreenCupsDTO import GreenCupsDTO
from alipay.aop.api.domain.ItemOrderInfoDTO import ItemOrderInfoDTO
from alipay.aop.api.domain.OrderGoodsDTO import OrderGoodsDTO
from alipay.aop.api.domain.OrderLogisticsInformationRequestDTO import OrderLogisticsInformationRequestDTO
from alipay.aop.api.domain.UserInformation import UserInformation
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReceiptOrderDTO(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_uid: Optional[str] = None
    amount: Optional[str] = None
    belong_merchant_info: Optional[BelongMerchantInfoDTO] = None
    borrow_time: Optional[str] = None
    buyer_info: Optional[UserInformation] = None
    currency: Optional[str] = None
    discount_amount: Optional[str] = None
    discount_info_list: Optional[List[DiscountInfoDataDTO]] = None
    environmental_info: Optional[List[EnviromentalInfoDTO]] = None
    good_expiration_list: Optional[List[GoodExpirationListDTO]] = None
    green_cups_list: Optional[List[GreenCupsDTO]] = None
    invoice_entry: Optional[str] = None
    is_alipay_ticket: Optional[str] = None
    item_order_list: Optional[List[ItemOrderInfoDTO]] = None
    location: Optional[str] = None
    logistics_info_list: Optional[List[OrderLogisticsInformationRequestDTO]] = None
    merchant_name: Optional[str] = None
    order_create_time: Optional[str] = None
    order_goods_list: Optional[List[OrderGoodsDTO]] = None
    order_link: Optional[str] = None
    order_modified_time: Optional[str] = None
    order_pay_time: Optional[str] = None
    order_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_type: Optional[str] = None
    shop_address: Optional[str] = None
    shop_contract: Optional[str] = None
    shop_name: Optional[str] = None
    shop_type: Optional[str] = None
    terminal_id: Optional[str] = None
    trade_no: Optional[str] = None
    trade_type: Optional[str] = None
