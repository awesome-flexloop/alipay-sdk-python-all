#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AnswerSelectDTO import AnswerSelectDTO
from alipay.aop.api.domain.AttrPathItemDTO import AttrPathItemDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateAnswerDTO(AlipayModel):
    attr_path: Optional[List[AttrPathItemDTO]] = None
    exp: Optional[str] = None
    initial_value: Optional[str] = None
    label_name: Optional[str] = None
    parent_exp: Optional[str] = None
    parent_id: Optional[str] = None
    parent_result: Optional[str] = None
    placeholder: Optional[str] = None
    selects: Optional[List[AnswerSelectDTO]] = None
    type: Optional[str] = None
    voucher_id: Optional[str] = None
