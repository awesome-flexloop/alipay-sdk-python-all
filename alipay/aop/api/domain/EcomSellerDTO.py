#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsOpenApplicationInfoDTO import InsOpenApplicationInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcomSellerDTO(AlipayModel):
    address: Optional[str] = None
    alipay_id: Optional[str] = None
    alipay_open_id: Optional[str] = None
    application_info: Optional[InsOpenApplicationInfoDTO] = None
    attributes: Optional[str] = None
    bank_card_holder_name: Optional[str] = None
    bank_card_no: Optional[str] = None
    bank_id: Optional[str] = None
    bank_name: Optional[str] = None
    bill_account_type: Optional[str] = None
    id_card_no: Optional[str] = None
    id_card_type: Optional[str] = None
    main_cat_order_count_of_platform: Optional[str] = None
    main_cat_refund_exchange_rate_of_platform: Optional[str] = None
    phone: Optional[str] = None
    real_name: Optional[str] = None
    seller_id: Optional[str] = None
    seller_nick: Optional[str] = None
    seller_order_count: Optional[str] = None
    seller_order_refund_exchange_rate: Optional[str] = None
    seller_user_type: Optional[str] = None
