#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CommonQaDTO import CommonQaDTO
from alipay.aop.api.domain.DocDTO import DocDTO
from alipay.aop.api.domain.GovOrgServiceDTO import GovOrgServiceDTO
from alipay.aop.api.domain.ServiceItemDTO import ServiceItemDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryCorpusBatchSyncModel(AlipayModel):
    bot_id: Optional[str] = None
    corpus_type: Optional[str] = None
    doc_list: Optional[List[DocDTO]] = None
    faq_list: Optional[List[CommonQaDTO]] = None
    item_list: Optional[List[ServiceItemDTO]] = None
    service_list: Optional[List[GovOrgServiceDTO]] = None
