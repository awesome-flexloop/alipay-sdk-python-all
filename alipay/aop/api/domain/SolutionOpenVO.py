#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContractTemplateOpenVO import ContractTemplateOpenVO
from alipay.aop.api.domain.SolutionAttributeInfoOpenVO import SolutionAttributeInfoOpenVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SolutionOpenVO(AlipayModel):
    attribute_vo_list: Optional[List[SolutionAttributeInfoOpenVO]] = None
    extend_mode: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    solution_code: Optional[str] = None
    solution_desc: Optional[str] = None
    solution_name: Optional[str] = None
    template_list: Optional[List[ContractTemplateOpenVO]] = None
