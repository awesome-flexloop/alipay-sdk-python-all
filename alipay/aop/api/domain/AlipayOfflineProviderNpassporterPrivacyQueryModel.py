#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderNpassporterPrivacyQueryModel(AlipayModel):
    alipay_id: Optional[str] = None
    open_id: Optional[str] = None
    out_encrypt_cert_no_list: Optional[str] = None
    project_id: Optional[str] = None
    solution_type: Optional[str] = None
    sub_project_id: Optional[str] = None
