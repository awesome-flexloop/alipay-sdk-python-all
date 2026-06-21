#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PhoneCardAddressModel import PhoneCardAddressModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationDistributionPhonecardnoQueryModel(AlipayModel):
    item_id: Optional[str] = None
    phone_card_address: Optional[PhoneCardAddressModel] = None
