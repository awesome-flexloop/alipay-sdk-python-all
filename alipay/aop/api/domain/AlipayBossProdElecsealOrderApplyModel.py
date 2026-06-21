#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AntlawSignOperator import AntlawSignOperator
from alipay.aop.api.domain.SealPageInfo import SealPageInfo
from alipay.aop.api.domain.SealRequestInfo import SealRequestInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdElecsealOrderApplyModel(AlipayModel):
    app_name: Optional[str] = None
    app_version: Optional[str] = None
    business_unique_id: Optional[str] = None
    file_oss_key: Optional[str] = None
    first_party: Optional[AntlawSignOperator] = None
    hash_value: Optional[str] = None
    seal_page_info_list: Optional[List[SealPageInfo]] = None
    seal_request_mode: Optional[str] = None
    second_parties: Optional[List[AntlawSignOperator]] = None
    unified_page_index_list: Optional[str] = None
    unified_seal_request_info: Optional[SealRequestInfo] = None
