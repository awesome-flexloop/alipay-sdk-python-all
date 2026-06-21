#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdPageprincipalbymmQueryModel(AlipayModel):
    alipay_oid: Optional[str] = None
    biz_token: Optional[str] = None
    current: Optional[str] = None
    key_word: Optional[str] = None
    page_size: Optional[str] = None
    principal_tag: Optional[str] = None
    status: Optional[str] = None
