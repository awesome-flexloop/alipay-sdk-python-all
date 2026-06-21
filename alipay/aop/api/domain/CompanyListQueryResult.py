#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CompanyBaseVO import CompanyBaseVO
from alipay.aop.api.domain.CorpCompanyVO import CorpCompanyVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CompanyListQueryResult(AlipayModel):
    company_base_model_list: Optional[List[CompanyBaseVO]] = None
    data: Optional[List[CorpCompanyVO]] = None
    field_info_list: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    paging: Optional[str] = None
    total: Optional[str] = None
