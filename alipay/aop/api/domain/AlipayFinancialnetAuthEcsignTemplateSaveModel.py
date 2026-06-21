#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CorporateSealRectOpenVO import CorporateSealRectOpenVO
from alipay.aop.api.domain.MultilineTextRectOpenVO import MultilineTextRectOpenVO
from alipay.aop.api.domain.PersonalSealRectOpenVO import PersonalSealRectOpenVO
from alipay.aop.api.domain.TimeStampRectOpenVO import TimeStampRectOpenVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinancialnetAuthEcsignTemplateSaveModel(AlipayModel):
    corporate_seal_rects: Optional[List[CorporateSealRectOpenVO]] = None
    multiline_text_rects: Optional[List[MultilineTextRectOpenVO]] = None
    personal_seal_rects: Optional[List[PersonalSealRectOpenVO]] = None
    singleline_text_rects: Optional[List[MultilineTextRectOpenVO]] = None
    template_file_id: Optional[str] = None
    template_file_type: Optional[str] = None
    template_id: Optional[str] = None
    template_memo: Optional[str] = None
    template_name: Optional[str] = None
    time_stamp_rects: Optional[List[TimeStampRectOpenVO]] = None
