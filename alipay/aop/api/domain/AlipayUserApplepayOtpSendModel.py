#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserApplepayOtpSendModel(AlipayModel):
    provisioning_bundle_identifier: Optional[str] = None
    resolution_method_identifier: Optional[str] = None
