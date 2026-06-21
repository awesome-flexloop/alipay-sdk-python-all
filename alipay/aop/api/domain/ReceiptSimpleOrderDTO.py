#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DiscountInfoDataDTO import DiscountInfoDataDTO
from alipay.aop.api.domain.ItemOrderInfoDTO import ItemOrderInfoDTO
from alipay.aop.api.domain.ReceiptMerchantExtendInfo import ReceiptMerchantExtendInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReceiptSimpleOrderDTO(AlipayModel):
    alipay_amount: Optional[str] = None
    alipay_amout: Optional[str] = None
    alipay_open_id: Optional[str] = None
    alipay_uid: Optional[str] = None
    amount: Optional[str] = None
    currency: Optional[str] = None
    discount_amount: Optional[str] = None
    discount_info_list: Optional[List[DiscountInfoDataDTO]] = None
    invoice_entry: Optional[str] = None
    item_order_list: Optional[List[ItemOrderInfoDTO]] = None
    merchant_extend_info: Optional[ReceiptMerchantExtendInfo] = None
    merchant_name: Optional[str] = None
    order_create_time: Optional[str] = None
    order_link: Optional[str] = None
    order_modified_time: Optional[str] = None
    order_pay_time: Optional[str] = None
    order_type: Optional[str] = None
    other_pay_amount: Optional[str] = None
    out_biz_no: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_type: Optional[str] = None
    shop_address: Optional[str] = None
    shop_contract: Optional[str] = None
    shop_name: Optional[str] = None
    shop_type: Optional[str] = None
    trade_no: Optional[str] = None
    trade_type: Optional[str] = None
