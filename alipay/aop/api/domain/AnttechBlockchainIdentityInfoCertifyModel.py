#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainIdentityInfoCertifyModel(AlipayModel):
    alipay_uid: Optional[str] = None
    biz_code: Optional[str] = None
    biz_id: Optional[str] = None
    certify_enum: Optional[str] = None
    channel: Optional[str] = None
    ep_cert_name: Optional[str] = None
    ep_cert_no: Optional[str] = None
    ep_cert_no_type: Optional[str] = None
    l_person_cert_name: Optional[str] = None
    l_person_cert_no: Optional[str] = None
    l_person_certno_type: Optional[str] = None
    owner_name: Optional[str] = None
    owner_uid: Optional[str] = None
    person_cert_no: Optional[str] = None
    person_cert_type: Optional[str] = None
    person_name: Optional[str] = None
