#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AdUserQualification import AdUserQualification
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportAdAduserqualificationCreateModel(AlipayModel):
    ad_user_id: Optional[str] = None
    ad_user_qualification: Optional[AdUserQualification] = None
