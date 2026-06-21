#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserPeerpayprodAgreementSignModel(AlipayModel):
    alipay_related_uid: Optional[str] = None
    alipay_user_id: Optional[str] = None
    quota: Optional[str] = None
    relation_name: Optional[str] = None
    request_from: Optional[str] = None
