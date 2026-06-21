#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserApplepayProvisioningbundleModifyModel(AlipayModel):
    action: Optional[str] = None
    otp_value: Optional[str] = None
    provisioning_bundle_identifier: Optional[str] = None
    reference_identifier: Optional[str] = None
