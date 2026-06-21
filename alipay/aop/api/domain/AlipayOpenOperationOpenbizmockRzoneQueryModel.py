#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOperationOpenbizmockRzoneQueryModel(AlipayModel):
    test_json: Optional[str] = None
    uid: Optional[str] = None
    uid_openid: Optional[str] = None
