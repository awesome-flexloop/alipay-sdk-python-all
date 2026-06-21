#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PhoneCardAddressModel import PhoneCardAddressModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationDistributionPhonecardPreconsultModel(AlipayModel):
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    item_id: Optional[str] = None
    phone_card_address: Optional[PhoneCardAddressModel] = None
