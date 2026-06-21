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
class ContractTemplateOpenVO(AlipayModel):
    corporate_seal_rects: Optional[List[CorporateSealRectOpenVO]] = None
    multiline_text_rects: Optional[List[MultilineTextRectOpenVO]] = None
    must_read: Optional[str] = None
    personal_seal_rects: Optional[List[PersonalSealRectOpenVO]] = None
    preview_url: Optional[str] = None
    singleline_text_rects: Optional[List[MultilineTextRectOpenVO]] = None
    template_id: Optional[str] = None
    template_memo: Optional[str] = None
    template_name: Optional[str] = None
    template_source: Optional[str] = None
    template_type: Optional[str] = None
    time_stamp_rects: Optional[List[TimeStampRectOpenVO]] = None
