#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMerchantOperatorSearchQueryModel(AlipayModel):
    auth_code: Optional[str] = None
    dept_ids: Optional[str] = None
    dept_paths: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    role_ids: Optional[str] = None
    search_key: Optional[str] = None
    status: Optional[str] = None
    unassign: Optional[str] = None
