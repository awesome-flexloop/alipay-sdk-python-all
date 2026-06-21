#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Principal import Principal
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignTask(AlipayModel):
    biz_data: Optional[str] = None
    biz_id: Optional[str] = None
    cb_type: Optional[str] = None
    cb_url: Optional[str] = None
    cert_sign_type: Optional[str] = None
    enter_type: Optional[str] = None
    principal_list: Optional[List[Principal]] = None
    signer_type: Optional[str] = None
    task_expire: Optional[str] = None
