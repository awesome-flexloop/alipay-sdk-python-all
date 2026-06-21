#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FraudData import FraudData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserApplepayProvisioningbundleQueryModel(AlipayModel):
    encryption_cert_chain: Optional[str] = None
    encryption_version: Optional[str] = None
    fraud_data: Optional[FraudData] = None
    locale: Optional[str] = None
    private_encryption_cert_chain: Optional[str] = None
    provisioning_bundle_identifier: Optional[str] = None
    reference_identifier: Optional[str] = None
    x_pod: Optional[str] = None
