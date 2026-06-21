#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContextMap import ContextMap
from alipay.aop.api.domain.PaperSealDisplayOpenApiDTO import PaperSealDisplayOpenApiDTO
from alipay.aop.api.domain.PeopleOpenApiDTO import PeopleOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaperSealExtOpenApiRequest(AlipayModel):
    context: Optional[ContextMap] = None
    copies_num: Optional[str] = None
    delay_days: Optional[str] = None
    delivery_type: Optional[str] = None
    display_info: Optional[List[PaperSealDisplayOpenApiDTO]] = None
    expect_finish_date: Optional[str] = None
    only_notify_sender: Optional[str] = None
    private_level: Optional[str] = None
    seal_file_type: Optional[str] = None
    sender: Optional[PeopleOpenApiDTO] = None
    tags: Optional[str] = None
