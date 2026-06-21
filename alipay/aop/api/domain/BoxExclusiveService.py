#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BoxExclusiveService(AlipayModel):
    ref_serv_code: Optional[str] = None
    ref_serv_name: Optional[str] = None
    ref_serv_type: Optional[str] = None
    serv_cat: Optional[str] = None
    serv_code: Optional[str] = None
    serv_desc: Optional[str] = None
    serv_id: Optional[str] = None
    serv_link: Optional[str] = None
    serv_logo: Optional[str] = None
    serv_name: Optional[str] = None
    serv_type: Optional[str] = None
