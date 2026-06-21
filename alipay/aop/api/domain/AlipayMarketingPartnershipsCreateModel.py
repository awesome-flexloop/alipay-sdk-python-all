#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MarketingAuthorizedData import MarketingAuthorizedData
from alipay.aop.api.domain.MarketingPartner import MarketingPartner
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingPartnershipsCreateModel(AlipayModel):
    authorized_data: Optional[MarketingAuthorizedData] = None
    partner: Optional[MarketingPartner] = None
