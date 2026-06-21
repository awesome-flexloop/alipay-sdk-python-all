#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CredentialsFraudData import CredentialsFraudData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayCodecApplepayCredentialsGetModel(AlipayModel):
    apple_signature: Optional[str] = None
    encryption_public_key_hash: Optional[str] = None
    fraud_data: Optional[CredentialsFraudData] = None
    has_zero_qr_codes: Optional[str] = None
    last_used_credential_identifier: Optional[str] = None
    number_to_fetch: Optional[str] = None
    payment_credential_type: Optional[str] = None
    provisioning_bundle_identifier: Optional[str] = None
