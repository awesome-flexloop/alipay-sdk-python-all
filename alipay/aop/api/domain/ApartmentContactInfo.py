#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApartmentContactInfo(AlipayModel):
    contact_alipay_account: Optional[str] = None
    contact_name: Optional[str] = None
    contact_profile_pic: Optional[str] = None
    enabled_lead_channels: Optional[str] = None
    im_url: Optional[str] = None
    mobile: Optional[str] = None
