#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.UpdateCustomerChannelAccountRequest import UpdateCustomerChannelAccountRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalCustomerchannelaccouModifyModel(AlipayModel):
    update_customer_channel_account_request: Optional[UpdateCustomerChannelAccountRequest] = None
