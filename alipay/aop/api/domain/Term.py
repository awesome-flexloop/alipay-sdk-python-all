#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Faculty import Faculty
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Term(AlipayModel):
    faculty_list: Optional[List[Faculty]] = None
    pinyin: Optional[str] = None
    synonyms: Optional[str] = None
    term_id: Optional[str] = None
    term_name: Optional[str] = None
    type: Optional[str] = None
