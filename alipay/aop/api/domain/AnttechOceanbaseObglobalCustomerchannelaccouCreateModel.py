#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreateCustomerChannelAccountRequest import CreateCustomerChannelAccountRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalCustomerchannelaccouCreateModel(AlipayModel):
    create_customer_channel_account_request: Optional[CreateCustomerChannelAccountRequest] = None
