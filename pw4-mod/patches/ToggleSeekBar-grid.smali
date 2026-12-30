.class public Lcom/android/systemui/settings/ToggleSeekBar;
.super Landroid/widget/SeekBar;
.source "ToggleSeekBar.java"


# instance fields
.field private mAccessibilityLabel:Ljava/lang/String;

.field private mBarHalf:F

.field private mBoxPaint:Landroid/graphics/Paint;

.field private mBtnArm:F

.field private mBtnHalf:F

.field private mCellBottom:F

.field private mCellInset:F

.field private mCellTop:F

.field private mCellW:F

.field private mCy:F

.field private mDensity:F

.field private mDownZone:I

.field private mFillPaint:Landroid/graphics/Paint;

.field private mListener:Landroid/widget/SeekBar$OnSeekBarChangeListener;

.field private mListenerChecked:Z

.field private mMinusCx:F

.field private mPitch:F

.field private mPlusCx:F

.field private mRadius:F

.field private mRect:Landroid/graphics/RectF;

.field private mSignPaint:Landroid/graphics/Paint;

.field private mStrokePaint:Landroid/graphics/Paint;

.field private mZoneBoundL:F

.field private mZoneBoundR:F

.field private mZoneW:F


# direct methods
.method public constructor <init>(Landroid/content/Context;)V
    .registers 2
    .param p1, "context"    # Landroid/content/Context;

    invoke-direct {p0, p1}, Landroid/widget/SeekBar;-><init>(Landroid/content/Context;)V

    return-void
.end method

.method public constructor <init>(Landroid/content/Context;Landroid/util/AttributeSet;)V
    .registers 3
    .param p1, "context"    # Landroid/content/Context;
    .param p2, "attrs"    # Landroid/util/AttributeSet;

    invoke-direct {p0, p1, p2}, Landroid/widget/SeekBar;-><init>(Landroid/content/Context;Landroid/util/AttributeSet;)V

    return-void
.end method

.method public constructor <init>(Landroid/content/Context;Landroid/util/AttributeSet;I)V
    .registers 4
    .param p1, "context"    # Landroid/content/Context;
    .param p2, "attrs"    # Landroid/util/AttributeSet;
    .param p3, "defStyleAttr"    # I

    invoke-direct {p0, p1, p2, p3}, Landroid/widget/SeekBar;-><init>(Landroid/content/Context;Landroid/util/AttributeSet;I)V

    return-void
.end method

.method private computeGeometry()V
    .registers 14

    invoke-virtual {p0}, Landroid/view/View;->getWidth()I

    move-result v0

    invoke-virtual {p0}, Landroid/view/View;->getHeight()I

    move-result v1

    invoke-virtual {p0}, Landroid/view/View;->getPaddingLeft()I

    move-result v2

    invoke-virtual {p0}, Landroid/view/View;->getPaddingRight()I

    move-result v3

    iget v6, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mDensity:F

    const/high16 v7, 0x42380000    # 46.0f

    mul-float/2addr v7, v6

    if-lez v0, :cond_z_ok

    int-to-float v8, v0

    const/high16 v9, 0x3f000000    # 0.5f

    mul-float/2addr v9, v8

    const/high16 v10, 0x40000000    # 2.0f

    mul-float v10, v7, v10

    cmpg-float v10, v10, v9

    if-lez v10, :cond_z_keep

    const/high16 v9, 0x3e800000    # 0.25f

    mul-float v7, v8, v9

    goto :cond_z_ok

    :cond_z_keep
    const/high16 v9, 0x40000000    # 2.0f

    mul-float/2addr v7, v9

    const/high16 v9, 0x3f000000    # 0.5f

    mul-float/2addr v7, v9

    :cond_z_ok
    iput v7, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mZoneW:F

    sub-int v4, v0, v3

    int-to-float v8, v2

    add-float/2addr v8, v7

    iput v8, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mZoneBoundL:F

    int-to-float v9, v4

    sub-float/2addr v9, v7

    iput v9, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mZoneBoundR:F

    sub-float v10, v9, v8

    const/high16 v11, 0x40000000    # 2.0f

    mul-float/2addr v11, v6

    const/high16 v12, 0x0    # 0.0f

    iput v12, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mCellW:F

    invoke-virtual {p0}, Landroid/widget/ProgressBar;->getMax()I

    move-result v5

    if-lez v5, :cond_geom_done

    cmpg-float v12, v10, v12

    if-lez v12, :cond_geom_done

    add-int/lit8 v3, v5, -0x1

    int-to-float v3, v3

    mul-float v12, v11, v3

    sub-float v12, v10, v12

    int-to-float v3, v5

    div-float v12, v12, v3

    const/high16 v3, 0x0    # 0.0f

    cmpg-float v3, v12, v3

    if-lez v3, :cond_geom_done

    iput v12, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mCellW:F

    add-float v3, v12, v11

    iput v3, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mPitch:F

    int-to-float v8, v1

    const/high16 v9, 0x40000000    # 2.0f

    div-float v8, v8, v9

    iput v8, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mCy:F

    const/high16 v9, 0x41100000    # 9.0f

    mul-float/2addr v9, v6

    const v10, 0x3f19999a    # 0.6f

    mul-float v10, v12, v10

    cmpg-float v11, v9, v10

    if-lez v11, :cond_hw_ok

    move v9, v10

    :cond_hw_ok
    const/high16 v10, 0x40800000    # 4.0f

    mul-float/2addr v10, v6

    int-to-float v11, v1

    sub-float/2addr v11, v10

    cmpg-float v10, v9, v11

    if-lez v10, :cond_ch_ok

    move v9, v11

    :cond_ch_ok
    const/high16 v10, 0x3f000000    # 0.5f

    mul-float v10, v9, v10

    sub-float v11, v8, v10

    iput v11, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mCellTop:F

    add-float v12, v11, v9

    iput v12, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mCellBottom:F

    const/high16 v9, 0x3f000000    # 0.5f

    mul-float v9, v9, v6

    iput v9, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mCellInset:F

    const/high16 v9, 0x42100000    # 36.0f

    mul-float/2addr v9, v6

    const/high16 v10, 0x40800000    # 4.0f

    mul-float/2addr v10, v6

    int-to-float v11, v1

    sub-float/2addr v11, v10

    cmpg-float v10, v9, v11

    if-lez v10, :cond_btn_h1

    move v9, v11

    :cond_btn_h1
    const v10, 0x3f4ccccd    # 0.8f

    mul-float/2addr v10, v7

    cmpg-float v11, v9, v10

    if-lez v11, :cond_btn_ok

    move v9, v10

    :cond_btn_ok
    const/high16 v10, 0x3f000000    # 0.5f

    mul-float v10, v9, v10

    iput v10, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mBtnHalf:F

    const v10, 0x3e99999a    # 0.3f

    mul-float v10, v9, v10

    iput v10, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mBtnArm:F

    const/high16 v11, 0x40c00000    # 6.0f

    mul-float v11, v11, v6

    iput v11, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mRadius:F

    const/high16 v11, 0x3fa00000    # 1.25f

    mul-float v11, v11, v6

    iput v11, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mBarHalf:F

    int-to-float v11, v2

    const/high16 v9, 0x3f000000    # 0.5f

    mul-float v12, v7, v9

    add-float/2addr v11, v12

    iput v11, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mMinusCx:F

    int-to-float v11, v4

    mul-float v12, v7, v9

    sub-float/2addr v11, v12

    iput v11, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mPlusCx:F

    :cond_geom_done
    return-void
.end method

.method private ensureListener()V
    .registers 5

    iget-boolean v0, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mListenerChecked:Z

    if-eqz v0, :cond_not_checked

    return-void

    :cond_not_checked
    const/4 v0, 0x1

    iput-boolean v0, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mListenerChecked:Z

    :try_start_0
    const-class v0, Landroid/widget/SeekBar;

    const-string v1, "mOnSeekBarChangeListener"

    invoke-virtual {v0, v1}, Ljava/lang/Class;->getDeclaredField(Ljava/lang/String;)Ljava/lang/reflect/Field;

    move-result-object v0

    const/4 v1, 0x1

    invoke-virtual {v0, v1}, Ljava/lang/reflect/Field;->setAccessible(Z)V

    invoke-virtual {v0, p0}, Ljava/lang/reflect/Field;->get(Ljava/lang/Object;)Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Landroid/widget/SeekBar$OnSeekBarChangeListener;

    iput-object v0, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mListener:Landroid/widget/SeekBar$OnSeekBarChangeListener;
    :try_end_0
    .catch Ljava/lang/Throwable; {:try_start_0 .. :try_end_0} :catch_0

    goto :goto_done

    :catch_0
    move-exception v0

    :goto_done
    return-void
.end method

.method private initPaints()V
    .registers 8

    iget-object v0, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mFillPaint:Landroid/graphics/Paint;

    if-eqz v0, :cond_do_init

    return-void

    :cond_do_init
    invoke-virtual {p0}, Landroid/view/View;->getResources()Landroid/content/res/Resources;

    move-result-object v0

    invoke-virtual {v0}, Landroid/content/res/Resources;->getDisplayMetrics()Landroid/util/DisplayMetrics;

    move-result-object v0

    iget v0, v0, Landroid/util/DisplayMetrics;->density:F

    iput v0, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mDensity:F

    const/high16 v2, -0x1000000

    sget-object v3, Landroid/graphics/Paint$Style;->FILL:Landroid/graphics/Paint$Style;

    sget-object v4, Landroid/graphics/Paint$Style;->STROKE:Landroid/graphics/Paint$Style;

    new-instance v1, Landroid/graphics/Paint;

    invoke-direct {v1}, Landroid/graphics/Paint;-><init>()V

    invoke-virtual {v1, v2}, Landroid/graphics/Paint;->setColor(I)V

    invoke-virtual {v1, v3}, Landroid/graphics/Paint;->setStyle(Landroid/graphics/Paint$Style;)V

    iput-object v1, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mFillPaint:Landroid/graphics/Paint;

    new-instance v1, Landroid/graphics/Paint;

    invoke-direct {v1}, Landroid/graphics/Paint;-><init>()V

    invoke-virtual {v1, v2}, Landroid/graphics/Paint;->setColor(I)V

    invoke-virtual {v1, v4}, Landroid/graphics/Paint;->setStyle(Landroid/graphics/Paint$Style;)V

    const/high16 v5, 0x3f800000    # 1.0f

    mul-float/2addr v5, v0

    invoke-virtual {v1, v5}, Landroid/graphics/Paint;->setStrokeWidth(F)V

    iput-object v1, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mStrokePaint:Landroid/graphics/Paint;

    new-instance v1, Landroid/graphics/Paint;

    invoke-direct {v1}, Landroid/graphics/Paint;-><init>()V

    invoke-virtual {v1, v2}, Landroid/graphics/Paint;->setColor(I)V

    invoke-virtual {v1, v4}, Landroid/graphics/Paint;->setStyle(Landroid/graphics/Paint$Style;)V

    const/high16 v5, 0x3f800000    # 1.0f

    mul-float/2addr v5, v0

    invoke-virtual {v1, v5}, Landroid/graphics/Paint;->setStrokeWidth(F)V

    iput-object v1, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mSignPaint:Landroid/graphics/Paint;

    new-instance v1, Landroid/graphics/Paint;

    invoke-direct {v1}, Landroid/graphics/Paint;-><init>()V

    invoke-virtual {v1, v2}, Landroid/graphics/Paint;->setColor(I)V

    invoke-virtual {v1, v4}, Landroid/graphics/Paint;->setStyle(Landroid/graphics/Paint$Style;)V

    const/high16 v5, 0x3fc00000    # 1.5f

    mul-float/2addr v5, v0

    invoke-virtual {v1, v5}, Landroid/graphics/Paint;->setStrokeWidth(F)V

    iput-object v1, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mBoxPaint:Landroid/graphics/Paint;

    new-instance v1, Landroid/graphics/RectF;

    invoke-direct {v1}, Landroid/graphics/RectF;-><init>()V

    iput-object v1, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mRect:Landroid/graphics/RectF;

    return-void
.end method

.method private startTracking()V
    .registers 2

    invoke-direct {p0}, Lcom/android/systemui/settings/ToggleSeekBar;->ensureListener()V

    iget-object v0, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mListener:Landroid/widget/SeekBar$OnSeekBarChangeListener;

    if-eqz v0, :cond_0

    invoke-interface {v0, p0}, Landroid/widget/SeekBar$OnSeekBarChangeListener;->onStartTrackingTouch(Landroid/widget/SeekBar;)V

    :cond_0
    return-void
.end method

.method private step(I)V
    .registers 5
    .param p1, "delta"    # I

    invoke-virtual {p0}, Landroid/widget/ProgressBar;->getProgress()I

    move-result v0

    add-int/2addr v0, p1

    if-gez v0, :cond_low_ok

    const/4 v0, 0x0

    :cond_low_ok
    invoke-virtual {p0}, Landroid/widget/ProgressBar;->getMax()I

    move-result v1

    if-le v0, v1, :cond_high_ok

    move v0, v1

    :cond_high_ok
    invoke-virtual {p0}, Landroid/widget/ProgressBar;->getProgress()I

    move-result v2

    if-eq v0, v2, :cond_done

    invoke-virtual {p0, v0}, Landroid/widget/ProgressBar;->setProgress(I)V

    invoke-virtual {p0}, Landroid/view/View;->invalidate()V

    :cond_done
    return-void
.end method


.method private stopTracking()V
    .registers 2

    invoke-direct {p0}, Lcom/android/systemui/settings/ToggleSeekBar;->ensureListener()V

    iget-object v0, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mListener:Landroid/widget/SeekBar$OnSeekBarChangeListener;

    if-eqz v0, :cond_0

    invoke-interface {v0, p0}, Landroid/widget/SeekBar$OnSeekBarChangeListener;->onStopTrackingTouch(Landroid/widget/SeekBar;)V

    :cond_0
    return-void
.end method

.method private updateFromX(F)V
    .registers 8
    .param p1, "x"    # F

    invoke-virtual {p0}, Landroid/widget/ProgressBar;->getMax()I

    move-result v0

    if-lez v0, :cond_ret

    iget v1, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mCellW:F

    const/high16 v2, 0x0    # 0.0f

    cmpg-float v2, v1, v2

    if-lez v2, :cond_ret

    iget v1, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mPitch:F

    iget v2, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mZoneBoundL:F

    sub-float p1, p1, v2

    const/4 v3, 0x0

    const/high16 v4, 0x0    # 0.0f

    cmpg-float v4, p1, v4

    if-ltz v4, :cond_did_div

    div-float p1, p1, v1

    float-to-int v3, p1

    :cond_did_div
    if-lt v3, v0, :cond_clamped

    add-int/lit8 v3, v0, -0x1

    :cond_clamped
    add-int/lit8 v3, v3, 0x1

    invoke-virtual {p0}, Landroid/widget/ProgressBar;->getProgress()I

    move-result v4

    if-eq v3, v4, :cond_ret

    invoke-virtual {p0, v3}, Landroid/widget/ProgressBar;->setProgress(I)V

    invoke-virtual {p0}, Landroid/view/View;->invalidate()V

    :cond_ret
    return-void
.end method


.method private zoneForX(F)I
    .registers 4
    .param p1, "x"    # F

    iget v0, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mZoneBoundL:F

    cmpg-float v1, p1, v0

    if-gtz v1, :cond_mid

    const/4 v0, 0x1

    return v0

    :cond_mid
    iget v0, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mZoneBoundR:F

    cmpg-float v1, p1, v0

    if-gtz v1, :cond_plus

    const/4 v0, 0x0

    return v0

    :cond_plus
    const/4 v0, 0x2

    return v0
.end method



# virtual methods
.method public onDraw(Landroid/graphics/Canvas;)V
    .registers 16
    .param p1, "canvas"    # Landroid/graphics/Canvas;

    invoke-direct {p0}, Lcom/android/systemui/settings/ToggleSeekBar;->initPaints()V

    invoke-direct {p0}, Lcom/android/systemui/settings/ToggleSeekBar;->computeGeometry()V

    invoke-virtual {p0}, Landroid/widget/ProgressBar;->getMax()I

    move-result v0

    if-lez v0, :cond_od_ret

    invoke-virtual {p0}, Landroid/widget/ProgressBar;->getProgress()I

    move-result v2

    const/4 v1, 0x0

    :goto_loop
    if-ge v1, v0, :cond_loop_end

    int-to-float v3, v1

    iget v4, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mPitch:F

    mul-float/2addr v3, v4

    iget v4, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mZoneBoundL:F

    add-float/2addr v3, v4

    iget v4, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mCellW:F

    add-float v5, v3, v4

    iget-object v6, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mRect:Landroid/graphics/RectF;

    iget v7, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mCellTop:F

    iget v8, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mCellBottom:F

    if-ge v1, v2, :cond_hollow

    invoke-virtual {v6, v3, v7, v5, v8}, Landroid/graphics/RectF;->set(FFFF)V

    iget-object v9, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mFillPaint:Landroid/graphics/Paint;

    goto :goto_draw

    :cond_hollow
    iget v10, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mCellInset:F

    add-float/2addr v3, v10

    add-float/2addr v7, v10

    sub-float/2addr v5, v10

    sub-float/2addr v8, v10

    invoke-virtual {v6, v3, v7, v5, v8}, Landroid/graphics/RectF;->set(FFFF)V

    iget-object v9, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mStrokePaint:Landroid/graphics/Paint;

    :goto_draw
    invoke-virtual {p1, v6, v9}, Landroid/graphics/Canvas;->drawRect(Landroid/graphics/RectF;Landroid/graphics/Paint;)V

    add-int/lit8 v1, v1, 0x1

    goto :goto_loop

    :cond_loop_end
    iget-object v6, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mRect:Landroid/graphics/RectF;

    iget v3, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mMinusCx:F

    iget v4, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mBtnHalf:F

    iget v7, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mCy:F

    sub-float v5, v3, v4

    sub-float v8, v7, v4

    add-float v9, v3, v4

    add-float v10, v7, v4

    invoke-virtual {v6, v5, v8, v9, v10}, Landroid/graphics/RectF;->set(FFFF)V

    iget v11, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mRadius:F

    iget-object v12, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mBoxPaint:Landroid/graphics/Paint;

    invoke-virtual {p1, v6, v11, v11, v12}, Landroid/graphics/Canvas;->drawRoundRect(Landroid/graphics/RectF;FFLandroid/graphics/Paint;)V

    iget v3, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mMinusCx:F

    iget v4, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mBtnArm:F

    iget v7, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mCy:F

    iget v8, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mBarHalf:F

    sub-float v5, v3, v4

    sub-float v9, v7, v8

    add-float v10, v3, v4

    add-float v11, v7, v8

    invoke-virtual {v6, v5, v9, v10, v11}, Landroid/graphics/RectF;->set(FFFF)V

    iget-object v12, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mFillPaint:Landroid/graphics/Paint;

    invoke-virtual {p1, v6, v12}, Landroid/graphics/Canvas;->drawRect(Landroid/graphics/RectF;Landroid/graphics/Paint;)V

    iget v3, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mPlusCx:F

    iget v4, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mBtnHalf:F

    iget v7, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mCy:F

    sub-float v5, v3, v4

    sub-float v8, v7, v4

    add-float v9, v3, v4

    add-float v10, v7, v4

    invoke-virtual {v6, v5, v8, v9, v10}, Landroid/graphics/RectF;->set(FFFF)V

    iget v11, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mRadius:F

    iget-object v12, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mBoxPaint:Landroid/graphics/Paint;

    invoke-virtual {p1, v6, v11, v11, v12}, Landroid/graphics/Canvas;->drawRoundRect(Landroid/graphics/RectF;FFLandroid/graphics/Paint;)V

    iget v3, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mPlusCx:F

    iget v4, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mBtnArm:F

    iget v7, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mCy:F

    iget v8, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mBarHalf:F

    sub-float v5, v3, v4

    sub-float v9, v7, v8

    add-float v10, v3, v4

    add-float v11, v7, v8

    invoke-virtual {v6, v5, v9, v10, v11}, Landroid/graphics/RectF;->set(FFFF)V

    iget-object v12, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mFillPaint:Landroid/graphics/Paint;

    invoke-virtual {p1, v6, v12}, Landroid/graphics/Canvas;->drawRect(Landroid/graphics/RectF;Landroid/graphics/Paint;)V

    sub-float v5, v3, v8

    sub-float v9, v7, v4

    add-float v10, v3, v8

    add-float v11, v7, v4

    invoke-virtual {v6, v5, v9, v10, v11}, Landroid/graphics/RectF;->set(FFFF)V

    invoke-virtual {p1, v6, v12}, Landroid/graphics/Canvas;->drawRect(Landroid/graphics/RectF;Landroid/graphics/Paint;)V

    :cond_od_ret
    return-void
.end method

.method public onInitializeAccessibilityNodeInfo(Landroid/view/accessibility/AccessibilityNodeInfo;)V
    .registers 3
    .param p1, "info"    # Landroid/view/accessibility/AccessibilityNodeInfo;

    invoke-super {p0, p1}, Landroid/widget/SeekBar;->onInitializeAccessibilityNodeInfo(Landroid/view/accessibility/AccessibilityNodeInfo;)V

    iget-object v0, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mAccessibilityLabel:Ljava/lang/String;

    if-eqz v0, :cond_0

    invoke-virtual {p1, v0}, Landroid/view/accessibility/AccessibilityNodeInfo;->setText(Ljava/lang/CharSequence;)V

    :cond_0
    return-void
.end method

.method public onTouchEvent(Landroid/view/MotionEvent;)Z
    .registers 8
    .param p1, "event"    # Landroid/view/MotionEvent;

    invoke-virtual {p0}, Landroid/view/View;->isEnabled()Z

    move-result v0

    if-nez v0, :cond_en

    const/4 v0, 0x1

    invoke-virtual {p0, v0}, Landroid/view/View;->setEnabled(Z)V

    :cond_en
    invoke-virtual {p1}, Landroid/view/MotionEvent;->getActionMasked()I

    move-result v0

    if-nez v0, :cond_not_down

    invoke-direct {p0}, Lcom/android/systemui/settings/ToggleSeekBar;->initPaints()V

    invoke-direct {p0}, Lcom/android/systemui/settings/ToggleSeekBar;->computeGeometry()V

    invoke-virtual {p1}, Landroid/view/MotionEvent;->getX()F

    move-result v1

    invoke-direct {p0, v1}, Lcom/android/systemui/settings/ToggleSeekBar;->zoneForX(F)I

    move-result v2

    iput v2, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mDownZone:I

    invoke-direct {p0}, Lcom/android/systemui/settings/ToggleSeekBar;->startTracking()V

    if-nez v2, :cond_down_ret

    invoke-direct {p0, v1}, Lcom/android/systemui/settings/ToggleSeekBar;->updateFromX(F)V

    :cond_down_ret
    const/4 v0, 0x1

    return v0

    :cond_not_down
    const/4 v3, 0x1

    if-ne v0, v3, :cond_not_up

    iget v2, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mDownZone:I

    if-eqz v2, :cond_up_stop

    invoke-virtual {p1}, Landroid/view/MotionEvent;->getX()F

    move-result v1

    invoke-direct {p0, v1}, Lcom/android/systemui/settings/ToggleSeekBar;->zoneForX(F)I

    move-result v4

    if-ne v4, v2, :cond_up_stop

    if-ne v2, v3, :cond_plus

    const/4 v5, -0x1

    invoke-direct {p0, v5}, Lcom/android/systemui/settings/ToggleSeekBar;->step(I)V

    goto :cond_up_stop

    :cond_plus
    invoke-direct {p0, v3}, Lcom/android/systemui/settings/ToggleSeekBar;->step(I)V

    :cond_up_stop
    invoke-direct {p0}, Lcom/android/systemui/settings/ToggleSeekBar;->stopTracking()V

    const/4 v0, -0x1

    iput v0, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mDownZone:I

    const/4 v0, 0x1

    return v0

    :cond_not_up
    const/4 v3, 0x2

    if-ne v0, v3, :cond_not_move

    iget v2, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mDownZone:I

    if-nez v2, :cond_ret1

    invoke-virtual {p1}, Landroid/view/MotionEvent;->getX()F

    move-result v1

    invoke-direct {p0, v1}, Lcom/android/systemui/settings/ToggleSeekBar;->updateFromX(F)V

    :cond_ret1
    const/4 v0, 0x1

    return v0

    :cond_not_move
    const/4 v3, 0x3

    if-ne v0, v3, :cond_other

    invoke-direct {p0}, Lcom/android/systemui/settings/ToggleSeekBar;->stopTracking()V

    const/4 v0, -0x1

    iput v0, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mDownZone:I

    :cond_other
    const/4 v0, 0x1

    return v0
.end method

.method public setAccessibilityLabel(Ljava/lang/String;)V
    .registers 2
    .param p1, "label"    # Ljava/lang/String;

    iput-object p1, p0, Lcom/android/systemui/settings/ToggleSeekBar;->mAccessibilityLabel:Ljava/lang/String;

    return-void
.end method
