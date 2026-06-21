#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceYuntaskAccountbookQueryModel(AlipayModel):
    account_book_id: Optional[str] = None
    page: Optional[str] = None
    page_size: Optional[str] = None
    sign_user_id: Optional[str] = None
