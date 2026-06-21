#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PhoneCardAddressModel import PhoneCardAddressModel
from alipay.aop.api.domain.PhoneCardShippingAddressModel import PhoneCardShippingAddressModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationDistributionPhonecardorderCreateModel(AlipayModel):
    agreement_request_id: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    channel: Optional[str] = None
    check_code: Optional[str] = None
    contact_phone_number: Optional[str] = None
    item_id: Optional[str] = None
    order_id: Optional[str] = None
    order_total_fee: Optional[str] = None
    page_id: Optional[str] = None
    phone_card_address: Optional[PhoneCardAddressModel] = None
    phone_num: Optional[str] = None
    shipping_address: Optional[PhoneCardShippingAddressModel] = None
