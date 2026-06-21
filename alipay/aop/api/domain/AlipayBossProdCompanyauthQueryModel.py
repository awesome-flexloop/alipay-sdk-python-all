#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdCompanyauthQueryModel(AlipayModel):
    app_code: Optional[str] = None
    company_id_list: Optional[str] = None
    company_name: Optional[str] = None
    company_name_fuzzy: Optional[str] = None
    ou_code: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    paging: Optional[str] = None
    usage_scene: Optional[str] = None
