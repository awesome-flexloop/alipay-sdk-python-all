#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCommonAccountbookQueryModel(AlipayModel):
    account_book_id: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    sign_user_id: Optional[str] = None
    sign_user_open_id: Optional[str] = None
