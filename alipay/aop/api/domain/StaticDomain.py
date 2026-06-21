#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ErrorPageSetting import ErrorPageSetting
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StaticDomain(AlipayModel):
    cname: Optional[str] = None
    domain_name: Optional[str] = None
    domain_type: Optional[str] = None
    enable_https: Optional[str] = None
    error_page: Optional[ErrorPageSetting] = None
    index_file: Optional[str] = None
    status: Optional[str] = None
